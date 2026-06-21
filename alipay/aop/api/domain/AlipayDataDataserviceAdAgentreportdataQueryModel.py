#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAdAgentreportdataQueryModel(AlipayModel):
    alipay_pid: Optional[str] = None
    biz_token: Optional[str] = None
    conv_code_list: Optional[str] = None
    conv_time_join_rule: Optional[str] = None
    current: Optional[str] = None
    delivery_mode: Optional[str] = None
    end_date: Optional[str] = None
    page_size: Optional[str] = None
    principal_tag: Optional[str] = None
    principal_tag_list: Optional[str] = None
    query_type: Optional[str] = None
    show_conv_data: Optional[str] = None
    start_date: Optional[str] = None
