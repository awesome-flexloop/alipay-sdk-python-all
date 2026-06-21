#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SubShopInfo import SubShopInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiDiscountSolutionModifyModel(AlipayModel):
    activity_name: Optional[str] = None
    amount_budget: Optional[str] = None
    budget_warning_mail_list: Optional[str] = None
    budget_warning_mobile_no_list: Optional[str] = None
    budget_warning_money: Optional[str] = None
    end_time: Optional[str] = None
    install_num_str_list: Optional[str] = None
    max_money_limit: Optional[str] = None
    min_money_limit: Optional[str] = None
    solution_id: Optional[str] = None
    start_time: Optional[str] = None
    sub_shop_info: Optional[SubShopInfo] = None
