#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AlipassInstanceOpInfo import AlipassInstanceOpInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserPassInstancebatchAddModel(AlipayModel):
    instance_op_list: Optional[List[AlipassInstanceOpInfo]] = None
    recognition_info: Optional[str] = None
    recognition_type: Optional[str] = None
