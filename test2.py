from app.agents.orchestrator import AgentOrchestrator


def test_orchestrator():
    """
    Integration test for the complete Autonomous AI Agent.
    """

    print("=" * 60)
    print("Starting Autonomous AI Agent Test...")
    print("=" * 60)

    orchestrator = AgentOrchestrator()

    result = orchestrator.run(
        "Create a project proposal for launching an AI-powered customer support system for a retail company. Include objectives, timeline, budget assumptions, risks, and implementation steps."
    )

    print("\n========== RESULT ==========")
    print(f"Success        : {result.success}")
    print(f"Message        : {result.message}")
    print(f"Execution Time : {result.execution_time} sec")
    print(f"Document Path  : {result.document_path}")

    print("\nExecution Plan:")
    for task in result.execution_plan:
        try:
            print(f"  • {task.task}")
        except AttributeError:
            print(f"  • {task}")

    print("============================\n")

    # Assertions
    assert result.success is True
    assert result.document_path is not None
    assert result.document_path.endswith(".docx")

    print("✅ Integration Test Passed!")


if __name__ == "__main__":

    try:
        test_orchestrator()

    except AssertionError as e:
        print("\n❌ Test Failed")
        print(e)

    except Exception as e:
        print("\n❌ Application Error")
        print(e)
        raise