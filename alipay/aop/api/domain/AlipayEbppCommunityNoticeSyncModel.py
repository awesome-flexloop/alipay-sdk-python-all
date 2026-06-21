#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppCommunityNoticeSyncModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    city: Optional[str] = None
    community: Optional[str] = None
    community_short_name: Optional[str] = None
    county: Optional[str] = None
    detail_link_url: Optional[str] = None
    expired_time: Optional[str] = None
    is_top: Optional[str] = None
    notice_type: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_id: Optional[str] = None
    out_community_id: Optional[str] = None
    province: Optional[str] = None
    publisher: Optional[str] = None
    start_time: Optional[str] = None
    street: Optional[str] = None
    title: Optional[str] = None
