#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FindTextDTO import FindTextDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FindTextResponse(AlipayModel):
    text_list: Optional[List[FindTextDTO]] = None
