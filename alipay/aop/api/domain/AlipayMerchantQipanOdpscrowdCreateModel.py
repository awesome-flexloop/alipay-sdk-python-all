#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantQipanOdpscrowdCreateModel(AlipayModel):
    apply_channel_list: Optional[str] = None
    crowd_desc: Optional[str] = None
    crowd_name: Optional[str] = None
    external_crowd_code: Optional[str] = None
    hidden: Optional[str] = None
    identify_column: Optional[str] = None
    is_partition: Optional[str] = None
    partition_column: Optional[str] = None
    project: Optional[str] = None
    refresh_period: Optional[str] = None
    table: Optional[str] = None
    where_columns: Optional[str] = None
    where_condition: Optional[str] = None
