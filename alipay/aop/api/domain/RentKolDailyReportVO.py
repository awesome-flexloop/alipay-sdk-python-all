#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentKolDailyReportVO(AlipayModel):
    corp_name: Optional[str] = None
    date: Optional[str] = None
    nick_name: Optional[str] = None
    search_word: Optional[str] = None
    settled_cnt: Optional[str] = None
    settled_cnt_15_to_30: Optional[str] = None
    settled_cnt_over_30: Optional[str] = None
    share_type: Optional[str] = None
    to_be_settle_cnt: Optional[str] = None
    to_be_settle_cnt_15_to_30: Optional[str] = None
    to_be_settle_cnt_over_30: Optional[str] = None
    uv_cnt: Optional[str] = None
