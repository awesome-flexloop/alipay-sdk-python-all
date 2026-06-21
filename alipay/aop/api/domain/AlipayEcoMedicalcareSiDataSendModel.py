#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SiData import SiData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMedicalcareSiDataSendModel(AlipayModel):
    biz_type: Optional[str] = None
    city_code: Optional[str] = None
    extend_params: Optional[str] = None
    si_data: Optional[List[SiData]] = None
    sys_service_provider_id: Optional[str] = None
    target_notify_time: Optional[str] = None
