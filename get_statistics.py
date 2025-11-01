import os
import matplotlib.pyplot as plt


cropped_faces_folder = './cropped_faces'
images_folder = './images'

emotions, cropped_face_statistics, image_statistics = [], [], []
total_images, total_cropped_faces = None, None


def count_files(folder_path):
    """Counts the number of files in a directory."""
    count = 0
    for filename in os.listdir(folder_path):
        if os.path.isfile(os.path.join(folder_path, filename)):
            count += 1

    return count


def get_distributions(images_path, cropped_faces_path):
    for folder in os.listdir(images_path):
        emotions.append(folder)
        image_statistics.append(count_files(os.path.join(images_path, folder)))
    
    for folder in os.listdir(cropped_faces_path):
        cropped_face_statistics.append(count_files(os.path.join(cropped_faces_path, folder)))


get_distributions(images_folder, cropped_faces_folder)
total_images = sum(image_statistics)
total_cropped_faces = sum(cropped_face_statistics)


def get_distribution_percentages():
    distribution_percentages = []
    for faces_count in cropped_face_statistics:
        distribution_percentages.append(float(f"{(faces_count / total_cropped_faces) * 100:.2f}"))

    return distribution_percentages


def get_loss_percentages():
    loss_percentages = []
    for i in range(len(emotions)):
        loss_percentages.append(float(f"{((image_statistics[i] - cropped_face_statistics[i]) / image_statistics[i]) * 100:.2f}"))

    return loss_percentages


def display_statistic_charts(distribution_percentages, loss_percentages):
    # Create a figure with two subplots
    fig, (ax1, ax2) = plt.subplots(1, 2)
    fig.set_size_inches(16, 7)
    fig.subplots_adjust(bottom = 0.5)
    # Plot the first bar chart
    ax1.bar(emotions, distribution_percentages, color = ['red', 'orange', 'yellow', 'purple', 'green', 'blue', 'indigo'])
    ax1.set_title('Distribution of Emotions')
    ax1.set_xlabel('Emotions', labelpad = 20)
    ax1.set_ylabel('Distribution Percentage')
    for i, value in enumerate(distribution_percentages):
        ax1.text(i, value + 0.5, f"{value:.2f}%", ha = "center")
    # Plot the second bar chart
    ax2.bar(emotions, loss_percentages, color = ['red', 'orange', 'yellow', 'purple', 'green', 'blue', 'indigo'])
    ax2.set_title('Loss of Emotions')
    ax2.set_xlabel('Emotions', labelpad = 20)
    ax2.set_ylabel('Loss Percentage')
    for i, value in enumerate(loss_percentages):
        ax2.text(i, value + 0.5, f"{value:.2f}%", ha = "center")
    # Adjust layout to prevent overlap
    plt.tight_layout()

    # Display the plots
    plt.show()


display_statistic_charts(get_distribution_percentages(), get_loss_percentages())