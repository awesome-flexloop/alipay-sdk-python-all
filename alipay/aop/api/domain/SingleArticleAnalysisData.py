#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SingleArticleAnalysisData(AlipayModel):
    avg_read_time: Optional[str] = None
    date: Optional[str] = None
    deliver_user_cnt: Optional[str] = None
    expose_user_cnt: Optional[str] = None
    praise_user_cnt: Optional[str] = None
    read_user_cnt: Optional[str] = None
    reply_user_cnt: Optional[str] = None
    share_user_cnt: Optional[str] = None
    title: Optional[str] = None
