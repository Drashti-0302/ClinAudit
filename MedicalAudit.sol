// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract MedicalAudit {

    struct Diagnosis {
        string patientId;
        string prediction;
        uint256 confidence;
        string doctorId;
        string modelVersion;
        uint256 timestamp;
    }

    Diagnosis[] private records;

    event DiagnosisLogged(
        string patientId,
        string prediction,
        uint256 confidence,
        string doctorId,
        uint256 timestamp
    );

    function logDiagnosis(
        string memory patientId,
        string memory prediction,
        uint256 confidence,
        string memory doctorId,
        string memory modelVersion
    ) public {

        records.push(
            Diagnosis(
                patientId,
                prediction,
                confidence,
                doctorId,
                modelVersion,
                block.timestamp
            )
        );

        emit DiagnosisLogged(
            patientId,
            prediction,
            confidence,
            doctorId,
            block.timestamp
        );
    }

    function getDiagnosis(uint index)
        public
        view
        returns(
            string memory,
            string memory,
            uint256,
            string memory,
            string memory,
            uint256
        )
    {
        Diagnosis memory d = records[index];

        return (
            d.patientId,
            d.prediction,
            d.confidence,
            d.doctorId,
            d.modelVersion,
            d.timestamp
        );
    }

    function getRecordCount()
        public
        view
        returns(uint)
    {
        return records.length;
    }
}