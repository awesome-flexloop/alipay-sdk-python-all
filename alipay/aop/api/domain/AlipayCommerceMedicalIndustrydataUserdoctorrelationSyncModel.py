#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalIndustrydataUserdoctorrelationSyncModel(AlipayModel):
    biz_type: Optional[str] = None
    data_type: Optional[str] = None
    doctor_id_list: Optional[str] = None
    user_id_list: Optional[str] = None
    user_id_list_open_ids: Optional[str] = None
