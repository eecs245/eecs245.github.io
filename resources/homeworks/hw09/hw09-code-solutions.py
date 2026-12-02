"""EECS 245 Homework 9. Reference implementations for Problems 6 and 7."""


import numpy as np
from IPython.display import display
from sklearn.compose import make_column_transformer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import FunctionTransformer, OneHotEncoder, PolynomialFeatures


# Problem 6. One Hot Encoding in sklearn


def house_pipeline(X_train_houses, y_train_houses):
    model_big = make_pipeline(
        make_column_transformer(
                (OneHotEncoder(drop='first', handle_unknown='ignore'), ['Neighborhood', 'MS SubClass']),
            (FunctionTransformer(lambda x: x, validate=False),      ['Yr Sold', 'Year Built']),
            (PolynomialFeatures(degree=3, include_bias=False), ['Gr Liv Area']),
            remainder='drop'
        ),
        LinearRegression()
    )

    model_big.fit(X_train_houses, y_train_houses)
    return model_big


def house_pipeline_metrics(X_train_houses, y_train_houses, X_test_houses, y_test_houses):
    model = house_pipeline(X_train_houses, y_train_houses)
    train_mse = mean_squared_error(y_train_houses, model.predict(X_train_houses))
    test_mse = mean_squared_error(y_test_houses, model.predict(X_test_houses))
    return train_mse, test_mse, len(model[-1].coef_) + 1


# Problem 7. Implementing Gradient Descent


def tukey(y_actual, y_pred, c=50):
    error = y_actual - y_pred
    if np.abs(error) <= c:
        return 1 - (1 - (error / c) ** 2) ** 3
    else:
        return 1


def tukey_gradient(w, X_train_commutes, y_train_commutes):
    gradient = np.array([0.0, 0.0])
    n = len(X_train_commutes)
    for i in range(len(X_train_commutes)):
        y_pred_i = w[0] + w[1] * X_train_commutes[i]
        error_i = y_train_commutes[i] - y_pred_i
        if np.abs(error_i) <= 50:
            partial_w0 = (-1) * (6 / (50 ** 2)) * error_i * (1 - (error_i / 50) ** 2) ** 2
            # partial_w0 = -6 * (1 - (error_i / 50) ** 2) ** 2 * (error_i / 2500) # -> alternate way
            partial_w1 = partial_w0 * X_train_commutes[i]
            gradient[0] += partial_w0
            gradient[1] += partial_w1

        # If the error is > 50,
        # the loss is constant,
        # so both partial derivatives are 0.
        else:
            pass

    return gradient / n


def run_gradient_descent_tukey(w_initial, alpha, X_train_commutes, y_train_commutes, tol=0.0001, verbose=False):
    steps = [w_initial]
    w = w_initial
    current_risk = np.mean([tukey(y_train_commutes[i], w[0] + w[1] * X_train_commutes[i]) for i in range(len(X_train_commutes))])
    while np.linalg.norm(tukey_gradient(w, X_train_commutes, y_train_commutes)) >= tol and len(steps) <= 49999:
        if verbose and (len(steps) - 1) % 1000 == 0:
            current_risk = np.mean([tukey(y_train_commutes[i], w[0] + w[1] * X_train_commutes[i]) for i in range(len(X_train_commutes))])
            display(f'iteration {len(steps) - 1}; w: {w.round(4)}, current empirical risk: {round(current_risk, 4)}; current gradient norm: {round(np.linalg.norm(tukey_gradient(w, X_train_commutes, y_train_commutes)), 4)}')
        w = w - alpha * tukey_gradient(w, X_train_commutes, y_train_commutes)
        steps.append(w)

    # We're not requiring students to do this final step, but it's useful.
    if verbose:
        display(f'iteration {len(steps)}; current empirical risk: {current_risk}; current gradient: {np.linalg.norm(tukey_gradient(w, X_train_commutes, y_train_commutes))}')
    return np.array(steps)
