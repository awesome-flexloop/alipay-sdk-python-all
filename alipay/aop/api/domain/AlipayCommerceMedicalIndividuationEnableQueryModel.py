#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalIndividuationEnableQueryModel(AlipayModel):
    config_id: Optional[str] = None
    org_id: Optional[str] = None
    out_user_id: Optional[str] = None
