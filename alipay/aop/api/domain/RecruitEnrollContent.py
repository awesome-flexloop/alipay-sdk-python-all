#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RecruitContentAppItem import RecruitContentAppItem
from alipay.aop.api.domain.RecruitContentMiniApp import RecruitContentMiniApp
from alipay.aop.api.domain.RecruitContentVoucherActivity import RecruitContentVoucherActivity
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecruitEnrollContent(AlipayModel):
    app_items: Optional[List[RecruitContentAppItem]] = None
    mini_apps: Optional[List[RecruitContentMiniApp]] = None
    voucher_activities: Optional[List[RecruitContentVoucherActivity]] = None
