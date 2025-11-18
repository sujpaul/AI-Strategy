{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {
    "vscode": {
     "languageId": "plaintext"
    }
   },
   "outputs": [],
   "source": [
    "from manim import *\n",
    "\n",
    "class SupportVectorMachineScene(Scene):\n",
    "    def construct(self):\n",
    "        # Title\n",
    "        title = Text(\"Support Vector Machine (SVM)\").to_edge(UP)\n",
    "        self.play(Write(title))\n",
    "        \n",
    "        # Draw Axes\n",
    "        axes = Axes(\n",
    "            x_range=[-3, 3, 1],\n",
    "            y_range=[-3, 3, 1],\n",
    "            axis_config={\"include_tip\": True},\n",
    "        ).add_coordinates()\n",
    "        labels = axes.get_axis_labels(x_label=\"X₁\", y_label=\"X₂\")\n",
    "        self.play(Create(axes), Write(labels))\n",
    "\n",
    "        # Data Points\n",
    "        positive_points = [\n",
    "            Dot(axes.coords_to_point(x, y), color=BLUE) for x, y in [(1, 1), (2, 2), (2, 0.5)]\n",
    "        ]\n",
    "        negative_points = [\n",
    "            Dot(axes.coords_to_point(x, y), color=RED) for x, y in [(-1, -1), (-2, -1.5), (-1, -2)]\n",
    "        ]\n",
    "\n",
    "        for point in positive_points + negative_points:\n",
    "            self.play(FadeIn(point))\n",
    "\n",
    "        # Decision Boundary\n",
    "        decision_line = axes.plot(lambda x: x, color=GREEN)\n",
    "        margin1 = axes.plot(lambda x: x + 0.5, color=YELLOW, stroke_dash_array=[0.1, 0.1])\n",
    "        margin2 = axes.plot(lambda x: x - 0.5, color=YELLOW, stroke_dash_array=[0.1, 0.1])\n",
    "\n",
    "        self.play(Create(decision_line), Write(Text(\"Decision Boundary\").next_to(decision_line, UP)))\n",
    "        self.play(Create(margin1), Create(margin2))\n",
    "\n",
    "        # Show Margins\n",
    "        self.play(Indicate(margin1), Indicate(margin2))\n",
    "        \n",
    "        # Support Vectors\n",
    "        support_vector_dots = [\n",
    "            Dot(axes.coords_to_point(1, 1), color=WHITE, radius=0.2).set_z_index(1),\n",
    "            Dot(axes.coords_to_point(-1, -1), color=WHITE, radius=0.2).set_z_index(1),\n",
    "        ]\n",
    "        for sv in support_vector_dots:\n",
    "            self.play(Flash(sv))\n",
    "\n",
    "        # Finish\n",
    "        self.wait()\n"
   ]
  }
 ],
 "metadata": {
  "language_info": {
   "name": "python"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 2
}
