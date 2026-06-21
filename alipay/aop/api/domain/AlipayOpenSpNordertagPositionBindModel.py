#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.NOrderTagBindResp import NOrderTagBindResp
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpNordertagPositionBindModel(AlipayModel):
    cloi_no: Optional[str] = None
    ext_param: Optional[NOrderTagBindResp] = None
    operate: Optional[str] = None
    position_id: Optional[str] = None
