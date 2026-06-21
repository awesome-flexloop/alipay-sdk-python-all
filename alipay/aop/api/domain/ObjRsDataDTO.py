#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RsData import RsData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ObjRsDataDTO(AlipayModel):
    obj_dim_key: Optional[str] = None
    rs_data: Optional[RsData] = None
