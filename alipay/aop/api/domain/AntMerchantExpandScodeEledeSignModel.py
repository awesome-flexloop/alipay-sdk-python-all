#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AddTagRequest import AddTagRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandScodeEledeSignModel(AlipayModel):
    add_tag_request: Optional[List[AddTagRequest]] = None
