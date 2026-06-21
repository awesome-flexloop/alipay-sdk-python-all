#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KbdishCookDetailInfo import KbdishCookDetailInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbdishCookInfo(AlipayModel):
    area: Optional[str] = None
    cook_channel: Optional[str] = None
    cook_ext_content: Optional[str] = None
    cook_id: Optional[str] = None
    cook_name: Optional[str] = None
    cook_version: Optional[str] = None
    create_user: Optional[str] = None
    end_date: Optional[str] = None
    end_time: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    kb_cook_detail_list: Optional[List[KbdishCookDetailInfo]] = None
    merchant_id: Optional[str] = None
    period_type: Optional[str] = None
    period_value: Optional[str] = None
    remarks: Optional[str] = None
    shop_list: Optional[str] = None
    source_from: Optional[str] = None
    start_date: Optional[str] = None
    start_time: Optional[str] = None
    status: Optional[str] = None
    update_user: Optional[str] = None
