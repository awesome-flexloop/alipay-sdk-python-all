#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EcgReportDatail import EcgReportDatail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalArchiveEcgSaveModel(AlipayModel):
    access_token: Optional[str] = None
    data_source: Optional[str] = None
    data_type: Optional[str] = None
    ecg_report_datail: Optional[List[EcgReportDatail]] = None
    member_id: Optional[str] = None
    open_id: Optional[str] = None
    user_id: Optional[str] = None
