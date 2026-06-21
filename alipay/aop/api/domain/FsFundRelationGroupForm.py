#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FsFundRelationDetailForm import FsFundRelationDetailForm
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FsFundRelationGroupForm(AlipayModel):
    fund_relation_details: Optional[List[FsFundRelationDetailForm]] = None
    fund_strategy: Optional[str] = None
    group_id: Optional[str] = None
