#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PromotePagePropertyInstance import PromotePagePropertyInstance
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PromotePageData(AlipayModel):
    biz_no: Optional[str] = None
    encrypt_uid: Optional[str] = None
    property_list: Optional[List[PromotePagePropertyInstance]] = None
