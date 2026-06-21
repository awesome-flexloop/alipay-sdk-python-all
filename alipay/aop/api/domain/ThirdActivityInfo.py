#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ThirdActivityInfo(AlipayModel):
    aggr_id: Optional[str] = None
    end_time: Optional[str] = None
    fund_type: Optional[str] = None
    install_num_list: Optional[str] = None
    max_money_limit: Optional[str] = None
    min_money_limit: Optional[str] = None
    name: Optional[str] = None
    start_time: Optional[str] = None
    status: Optional[str] = None
    subsidy_scope: Optional[str] = None
