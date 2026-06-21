#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TestCaseParam import TestCaseParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoAcceptanceTaskCreateModel(AlipayModel):
    case_list: Optional[List[TestCaseParam]] = None
    channel: Optional[str] = None
    company_id: Optional[str] = None
    company_name: Optional[str] = None
    creator_id: Optional[str] = None
    creator_nick: Optional[str] = None
    creator_user_type: Optional[str] = None
    industry: Optional[str] = None
    out_id: Optional[str] = None
    topic: Optional[str] = None
