"""
Persona Traversal Interface

This module defines the interface for persona-based graph traversal.
Personas evaluate node relevance and make traversal decisions.
"""

from abc import ABC, abstractmethod


class PersonaTraversalInterface(ABC):
    """
    Abstract base class defining the interface for persona traversal.
    """

    @abstractmethod
    def evaluate_node_relevance(self, persona, node):
        """
        Evaluate how relevant a graph node is to a given persona.

        Args:
            persona: The persona performing the evaluation.
            node: The graph node to evaluate.

        Returns:
            float: Relevance score between 0 and 1.

        TODO: Implement relevance evaluation logic
        """
        pass

    @abstractmethod
    def decide_traversal(self, current_node, available_nodes, persona):
        """
        Decide which nodes to traverse to next based on persona evaluation.

        Args:
            current_node: The current node in traversal.
            available_nodes: List of nodes that can be traversed to.
            persona: The persona making the decision.

        Returns:
            list: List of nodes to traverse to next.

        TODO: Implement traversal decision logic
        """
        pass

    @abstractmethod
    def get_traversal_path(self, start_node, persona, graph):
        """
        Get the complete traversal path for a persona starting from a node.

        Args:
            start_node: The starting node for traversal.
            persona: The persona performing traversal.
            graph: The graph being traversed.

        Returns:
            list: Ordered list of nodes in the traversal path.

        TODO: Implement path generation
        """
        pass