import cv2
import numpy as np

def show_image(title, img):
    cv2.imshow(title, img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

def basic_operations():
    img = cv2.imread("sample.jpg")
    if img is None:
        print("Error: sample.jpg not found")
        return
    
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(img, (7, 7), 0)
    edges = cv2.Canny(img, 100, 200)
    
    for name, image in [("gray", gray), ("blur", blurred), ("edges", edges)]:
        cv2.imwrite(f"output_{name}.jpg", image)
    
    for title, image in [("Original", img), ("Gray", gray), ("Blurred", blurred), ("Edges", edges)]:
        show_image(title, image)

def geometric_shapes():
    canvas = np.zeros((400, 400, 3), dtype="uint8")
    cv2.rectangle(canvas, (50, 50), (350, 150), (0, 255, 0), 3)
    cv2.circle(canvas, (200, 250), 75, (255, 0, 0), -1)
    cv2.line(canvas, (50, 350), (350, 350), (0, 0, 255), 4)
    cv2.putText(canvas, "OpenCV Demo", (60, 380), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
    cv2.imwrite("shapes.jpg", canvas)
    show_image("Shapes", canvas)

def video_stream(process_fn, title):
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Camera unavailable")
        return
    
    print(f"Press 'q' to quit")
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        processed = process_fn(frame)
        cv2.imshow(title, processed)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()

def main():
    options = {
        "1": ("Basic Image Operations", lambda: basic_operations()),
        "2": ("Draw Shapes & Text", lambda: geometric_shapes()),
        "3": ("Live Video Capture", lambda: video_stream(lambda f: cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), "Grayscale Feed")),
        "4": ("Live Edge Detection", lambda: video_stream(lambda f: cv2.Canny(f, 100, 200), "Edge Detection"))
    }
    
    print("\nOpenCV Practicals:")
    for k, (desc, _) in options.items():
        print(f"{k}. {desc}")
    
    choice = input("\nSelect (1-4): ").strip()
    if choice in options:
        options[choice][1]()
    else:
        print("Invalid selection")

if __name__ == "__main__":
    main()