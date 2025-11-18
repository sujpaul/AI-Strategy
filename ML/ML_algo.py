import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_classification, make_regression
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression, LinearRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

# Helper function for plotting decision boundaries
def plot_decision_boundary(clf, X, y, ax, title):
    h = .02  # Step size in the mesh
    x_min, x_max = X[:, 0].min() - 1, X[:, 0].max() + 1
    y_min, y_max = X[:, 1].min() - 1, X[:, 1].max() + 1
    xx, yy = np.meshgrid(np.arange(x_min, x_max, h),
                         np.arange(y_min, y_max, h))
    Z = clf.predict(np.c_[xx.ravel(), yy.ravel()])
    Z = Z.reshape(xx.shape)

    ax.contourf(xx, yy, Z, alpha=0.8, cmap=plt.cm.Paired)
    ax.scatter(X[:, 0], X[:, 1], c=y, edgecolors='k', cmap=plt.cm.Paired)
    ax.set_title(title)

# 1. Support Vector Machines with margins
X_svm, y_svm = make_classification(n_features=2, n_classes=2, n_redundant=0, n_clusters_per_class=1, random_state=42)
svc = SVC(kernel='linear', C=1, random_state=42)
svc.fit(X_svm, y_svm)
'''
# 2. Logistic Regression
X_log, y_log = make_classification(n_features=2, n_classes=2, n_redundant=0, n_clusters_per_class=1, random_state=42)
log_reg = LogisticRegression(random_state=42)
log_reg.fit(X_log, y_log)

# 3. Decision Tree
X_tree, y_tree = make_classification(n_features=2, n_classes=2, n_redundant=0, n_clusters_per_class=1, random_state=42)
tree = DecisionTreeClassifier(random_state=42)
tree.fit(X_tree, y_tree)

# 4. Random Forest
X_rf, y_rf = make_classification(n_features=2, n_classes=2, n_redundant=0, n_clusters_per_class=1, random_state=42)
rf = RandomForestClassifier(n_estimators=10, random_state=42)
rf.fit(X_rf, y_rf)

# 5. Linear Regression
X_lin, y_lin = make_regression(n_features=1, noise=10, random_state=42)
lin_reg = LinearRegression()
lin_reg.fit(X_lin, y_lin)

# 6. PCA with 4 components
X_pca = np.random.rand(100, 5)
X_scaled = StandardScaler().fit_transform(X_pca)
pca = PCA(n_components=4)
pca_transformed = pca.fit_transform(X_scaled)
'''
# Plotting
fig, axes = plt.subplots(3, 2, figsize=(15, 15))

# SVM with margins
plot_decision_boundary(svc, X_svm, y_svm, axes[0, 0], "SVM with Margins")
'''
# Logistic Regression
plot_decision_boundary(log_reg, X_log, y_log, axes[0, 1], "Logistic Regression")

# Decision Tree
plot_decision_boundary(tree, X_tree, y_tree, axes[1, 0], "Decision Tree")

# Random Forest
plot_decision_boundary(rf, X_rf, y_rf, axes[1, 1], "Random Forest")

# Linear Regression
axes[2, 0].scatter(X_lin, y_lin, color="blue", label="Data")
axes[2, 0].plot(X_lin, lin_reg.predict(X_lin), color="red", label="Prediction")
axes[2, 0].set_title("Linear Regression")
axes[2, 0].legend()

# PCA variance explained
axes[2, 1].bar(range(1, 5), pca.explained_variance_ratio_, tick_label=["PC1", "PC2", "PC3", "PC4"])
axes[2, 1].set_title("PCA Explained Variance")
axes[2, 1].set_ylabel("Variance Ratio")
'''
plt.tight_layout()
plt.show()
