#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AddTagResult import AddTagResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AddTagResponse(AlipayModel):
    add_tag_result: Optional[List[AddTagResult]] = None
