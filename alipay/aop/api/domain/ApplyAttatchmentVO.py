#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApplyAttatchmentVO(AlipayModel):
    apply_doc: Optional[str] = None
    auth_docs: Optional[str] = None
    bid_doc: Optional[str] = None
    business_licenses: Optional[str] = None
    corporation_cert: Optional[str] = None
    entrust_doc: Optional[str] = None
    legal_person_cert: Optional[str] = None
    merge_doc: Optional[str] = None
