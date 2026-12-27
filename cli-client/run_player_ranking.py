from dotenv import load_dotenv

from player_ranking import player_ranking, logging_config


def run():
    load_dotenv()
    logging_config.setup_logging()
    player_ranking.perform_evaluation()


if __name__ == "__main__":
    run()
