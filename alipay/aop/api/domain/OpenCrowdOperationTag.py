#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenCrowdOperationOption import OpenCrowdOperationOption
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenCrowdOperationTag(AlipayModel):
    operation_option_list: Optional[List[OpenCrowdOperationOption]] = None
    tag_code: Optional[str] = None
    tag_desc: Optional[str] = None
    tag_name: Optional[str] = None
