#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RaasMeterSyncData(AlipayModel):
    aggregate_term: Optional[str] = None
    aggregate_value: Optional[str] = None
    amount_term: Optional[str] = None
    biz_type: Optional[str] = None
    channel: Optional[str] = None
    count: Optional[str] = None
    data_id: Optional[str] = None
    gmt_end_time: Optional[str] = None
    gmt_start_time: Optional[str] = None
    meter_domain: Optional[str] = None
    product_code: Optional[str] = None
    site: Optional[str] = None
    status: Optional[str] = None
    tenant: Optional[str] = None
    time_partition: Optional[str] = None
    time_zone: Optional[str] = None
