#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AuthorizeDetailDTO import AuthorizeDetailDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AuthorizedRuleDTO(AlipayModel):
    authorized_detail_list: Optional[List[AuthorizeDetailDTO]] = None
    authorized_type: Optional[str] = None
