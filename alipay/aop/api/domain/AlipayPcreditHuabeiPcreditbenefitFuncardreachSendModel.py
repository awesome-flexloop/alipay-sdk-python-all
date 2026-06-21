#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiPcreditbenefitFuncardreachSendModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    biz_no: Optional[str] = None
    funka_dollar: Optional[str] = None
    open_id: Optional[str] = None
    solution_id: Optional[str] = None
