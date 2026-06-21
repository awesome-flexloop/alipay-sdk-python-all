#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndustryBkAgentRespInfo(AlipayModel):
    bindclrissr_id: Optional[str] = None
    bindpyeracctbk_id: Optional[str] = None
    bindtrx_id: Optional[str] = None
    bkpyeruser_code: Optional[str] = None
    estter_location: Optional[str] = None
