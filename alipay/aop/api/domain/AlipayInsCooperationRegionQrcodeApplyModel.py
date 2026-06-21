#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsCooperationRegionQrcodeApplyModel(AlipayModel):
    agent_id: Optional[str] = None
    agent_name: Optional[str] = None
    agent_phone: Optional[str] = None
    inst_id: Optional[str] = None
    prod_code_list: Optional[str] = None
    region_id: Optional[str] = None
    region_name: Optional[str] = None
