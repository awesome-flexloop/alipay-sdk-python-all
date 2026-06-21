#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppCommunityOwnercardmsgSyncModel(AlipayModel):
    biz_type: Optional[str] = None
    city: Optional[str] = None
    community: Optional[str] = None
    community_short_name: Optional[str] = None
    county: Optional[str] = None
    expired_time: Optional[str] = None
    id: Optional[str] = None
    is_top: Optional[str] = None
    link_url: Optional[str] = None
    out_id: Optional[str] = None
    province: Optional[str] = None
    publish_time: Optional[str] = None
    publisher: Optional[str] = None
    service_type: Optional[str] = None
    status: Optional[str] = None
    street: Optional[str] = None
    sub_biz_type: Optional[str] = None
    template_content: Optional[str] = None
    template_type: Optional[str] = None
    title: Optional[str] = None
