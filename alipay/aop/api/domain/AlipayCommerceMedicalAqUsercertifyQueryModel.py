#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalAqUsercertifyQueryModel(AlipayModel):
    access_token: Optional[str] = None
    aq_sub_id: Optional[str] = None
    biz_app_id: Optional[str] = None
