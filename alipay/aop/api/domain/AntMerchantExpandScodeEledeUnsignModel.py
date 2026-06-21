#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RemoveTagRequest import RemoveTagRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandScodeEledeUnsignModel(AlipayModel):
    remove_tag_request: Optional[List[RemoveTagRequest]] = None
