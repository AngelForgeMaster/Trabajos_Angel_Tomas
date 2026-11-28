#include <iostream>
#include <fstream>
#include <string>
#include <limits>

using namespace std;

void crearArchivo(string nombreArchivo) {
    ofstream archivo(nombreArchivo.c_str());
    if (archivo.is_open()) {
        archivo << "----------------------\n";
        cout << "Archivo creado correctamente." << endl;
        archivo.close();
    } else {
        cout << "Error al crear el archivo." << endl;
    }
}

void editarArchivo(string nombreArchivo) {
    ofstream archivo(nombreArchivo.c_str(), ios::app);
    char continuar = 'S';
    int contador = 1;

    if (!archivo.is_open()) {
        cout << "Error, primero debe crear el archivo." << endl;
        return;
    }

    do {
        string documento, nombre, apellido, correo;
        int edad;

        cout << "\n--- Datos del alumno # " << contador << " ---" << endl;

        cout << "Documento: ";
        cin >> documento;
        while (documento.empty()) {
            cout << "Documento invalido, ingrese de nuevo: ";
            cin >> documento;
        }

        cout << "Nombre: ";
        cin >> nombre;

        cout << "Apellido: ";
        cin >> apellido;

        cout << "Correo: ";
        cin >> correo;
        while (correo.find("@") == string::npos) {
            cout << "Correo invalido, debe contener '@'. Ingrese de nuevo: ";
            cin >> correo;
        }

        cout << "Edad: ";
        cin >> edad;
        while (cin.fail() || edad <= 0) {
            cin.clear();
            cin.ignore(numeric_limits<streamsize>::max(), '\n');
            cout << "Edad invalida, ingrese un numero positivo: ";
            cin >> edad;
        }

        archivo << "----------------------\n";
        archivo << "Datos del alumno # " << contador << "\n";
        archivo << "----------------------\n";
        archivo << "Documento: " << documento << "\n";
        archivo << "Nombre: " << nombre << "\n";
        archivo << "Apellido: " << apellido << "\n";
        archivo << "Correo: " << correo << "\n";
        archivo << "Edad: " << edad << "\n";

        contador++;

        cout << "Desea continuar registrando datos? (S/N): ";
        cin >> continuar;
        while (toupper(continuar) != 'S' && toupper(continuar) != 'N') {
            cout << "Opcion invalida. Ingrese S o N: ";
            cin >> continuar;
        }

    } while (toupper(continuar) == 'S');

    archivo.close();
    cout << "Datos guardados correctamente." << endl;
}

void imprimirArchivo(string nombreArchivo) {
    ifstream archivo(nombreArchivo.c_str());
    string linea;

    if (!archivo.is_open()) {
        cout << "Error, el archivo no existe o no se ha creado." << endl;
        return;
    }

    cout << "\n--- Contenido del archivo ---" << endl;
    while (getline(archivo, linea)) {
        cout << linea << endl;
    }

    archivo.close();
}

int main() {
    string nombreArchivo;
    int opcion;
    bool archivoCreado = false;

    cout << "Ingrese el nombre del archivo Ficha (sin extension): ";
    cin >> nombreArchivo;
    nombreArchivo = "Ficha_" + nombreArchivo + ".txt";

    do {
        cout << "\n===== MENU =====" << endl;
        cout << "1. Crear archivo" << endl;
        cout << "2. Editar archivo" << endl;
        cout << "3. Imprimir archivo" << endl;
        cout << "4. Salir" << endl;
        cout << "Seleccione una opcion: ";
        cin >> opcion;

        switch (opcion) {
            case 1:
                crearArchivo(nombreArchivo);
                archivoCreado = true;
                break;
            case 2:
                if (archivoCreado) {
                    editarArchivo(nombreArchivo);
                } else {
                    cout << "Debe crear el archivo primero (opcion 1)." << endl;
                }
                break;
            case 3:
                imprimirArchivo(nombreArchivo);
                break;
            case 4:
                cout << "Saliendo del programa..." << endl;
                break;
            default:
                cout << "Opcion invalida, intente de nuevo." << endl;
        }

    } while (opcion != 4);

    return 0;
}