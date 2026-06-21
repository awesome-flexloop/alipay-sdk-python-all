#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoantradePayArSignModel(AlipayModel):
    alipay_open_id: Optional[str] = None
    alipay_user_id: Optional[str] = None
    biz_scene: Optional[str] = None
    sign_param: Optional[str] = None
    site: Optional[str] = None
    site_open_id: Optional[str] = None
    site_user_id: Optional[str] = None
    sub_biz_scene: Optional[str] = None
