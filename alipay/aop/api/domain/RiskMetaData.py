#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RiskMetaData(AlipayModel):
    op_type: Optional[str] = None
    risk_meta_data_content: Optional[str] = None
    risk_meta_data_type: Optional[str] = None
