#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GFAOpenAPIBaseAcceptance import GFAOpenAPIBaseAcceptance
from alipay.aop.api.domain.GFAOpenAPICommand import GFAOpenAPICommand
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GFAOpenAPIDetailQueryResult(AlipayModel):
    acceptance_list: Optional[List[GFAOpenAPIBaseAcceptance]] = None
    command_list: Optional[List[GFAOpenAPICommand]] = None
