#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InsQueryPerson import InsQueryPerson
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsUnderwriteUserPolicyQueryModel(AlipayModel):
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    person: Optional[InsQueryPerson] = None
    product_list: Optional[str] = None
    status: Optional[str] = None
