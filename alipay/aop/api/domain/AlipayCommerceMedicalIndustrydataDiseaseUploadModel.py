#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DiseaseBaseData import DiseaseBaseData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalIndustrydataDiseaseUploadModel(AlipayModel):
    disease_list: Optional[List[DiseaseBaseData]] = None
    isv_pid: Optional[str] = None
    request_id: Optional[str] = None
