#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasTaxUserinfoQueryModel(AlipayModel):
    identify_account_no: Optional[str] = None
    identify_account_type: Optional[str] = None
