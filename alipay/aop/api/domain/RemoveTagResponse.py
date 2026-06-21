#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RemoveTagResult import RemoveTagResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RemoveTagResponse(AlipayModel):
    remove_tag_result: Optional[List[RemoveTagResult]] = None
