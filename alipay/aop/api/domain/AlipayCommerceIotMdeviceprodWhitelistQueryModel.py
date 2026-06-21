#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotMdeviceprodWhitelistQueryModel(AlipayModel):
    app_project_id: Optional[str] = None
    group_type: Optional[str] = None
    group_value: Optional[str] = None
    user_identify_type: Optional[str] = None
    user_identify_value: Optional[str] = None
