#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Datas import Datas
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceDataMonitordataSyncModel(AlipayModel):
    datas: Optional[List[Datas]] = None
    interface_version: Optional[str] = None
    product_code: Optional[str] = None
