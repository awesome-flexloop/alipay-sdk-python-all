#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcContractPageQueryModel(AlipayModel):
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    enterprise_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    scene_list: Optional[str] = None
    subject_id: Optional[str] = None
    subject_type: Optional[str] = None
