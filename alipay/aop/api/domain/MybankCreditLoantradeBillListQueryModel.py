#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.UserVo import UserVo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoantradeBillListQueryModel(AlipayModel):
    bill_no_list: Optional[str] = None
    bill_status_list: Optional[str] = None
    end_date: Optional[str] = None
    out_request_no: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    product_code: Optional[str] = None
    start_date: Optional[str] = None
    user: Optional[UserVo] = None
