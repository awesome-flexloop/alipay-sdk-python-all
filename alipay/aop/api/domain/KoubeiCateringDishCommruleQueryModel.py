#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringDishCommruleQueryModel(AlipayModel):
    biz_id: Optional[str] = None
    comm_group_id: Optional[str] = None
    group_detail_id: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    rule_id: Optional[str] = None
    rule_type: Optional[str] = None
