#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LinkTypeResult import LinkTypeResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LinkTypeListResult(AlipayModel):
    link_type_list: Optional[List[LinkTypeResult]] = None
