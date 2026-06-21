#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMedicalcareCommonDataSyncModel(AlipayModel):
    app_code: Optional[str] = None
    data_body: Optional[str] = None
    data_type: Optional[str] = None
    template_id: Optional[str] = None
    user_id: Optional[str] = None
