#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalThirdcodeSyncModel(AlipayModel):
    auth_data_scope: Optional[str] = None
    auth_data_valid_from: Optional[str] = None
    open_id: Optional[str] = None
    third_app_id: Optional[str] = None
    third_auth_code: Optional[str] = None
    user_id: Optional[str] = None
