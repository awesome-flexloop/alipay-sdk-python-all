#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiEnterpriseReimburseQueryModel(AlipayModel):
    partner_id: Optional[str] = None
    record_code: Optional[str] = None
    user_id: Optional[str] = None
