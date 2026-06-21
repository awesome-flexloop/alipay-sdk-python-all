#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalAuthorizeQueryModel(AlipayModel):
    device_sn: Optional[str] = None
    ftoken: Optional[str] = None
    open_id: Optional[str] = None
    org_no: Optional[str] = None
    user_id: Optional[str] = None
