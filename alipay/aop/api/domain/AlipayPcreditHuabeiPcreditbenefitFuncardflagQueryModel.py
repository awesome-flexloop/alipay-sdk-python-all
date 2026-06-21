#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiPcreditbenefitFuncardflagQueryModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    funk_edu_quan: Optional[str] = None
    open_id: Optional[str] = None
    query_hb_sign_flag: Optional[str] = None
    query_mobile: Optional[str] = None
    query_youth: Optional[str] = None
