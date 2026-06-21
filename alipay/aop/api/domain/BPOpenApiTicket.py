#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BPOpenApiTicket(AlipayModel):
    attachment: Optional[str] = None
    biz_app: Optional[str] = None
    biz_id: Optional[str] = None
    business_context: Optional[str] = None
    change_version: Optional[str] = None
    config_id: Optional[str] = None
    create_operator: Optional[str] = None
    create_operator_name: Optional[str] = None
    deal_url: Optional[str] = None
    description: Optional[str] = None
    detail_url: Optional[str] = None
    display_name: Optional[str] = None
    domain_id: Optional[str] = None
    duration: Optional[str] = None
    ext_property: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_end: Optional[str] = None
    gmt_modified: Optional[str] = None
    idempotent_id: Optional[str] = None
    info_values: Optional[str] = None
    instance_tnt_inst_id: Optional[str] = None
    ip_role_id: Optional[str] = None
    last_operate: Optional[str] = None
    level: Optional[str] = None
    modify_operator: Optional[str] = None
    modify_operator_name: Optional[str] = None
    name: Optional[str] = None
    parent_ticket_id: Optional[str] = None
    process_id: Optional[str] = None
    should_finish_time: Optional[str] = None
    state: Optional[str] = None
    third_party: Optional[str] = None
    tnt_inst_id: Optional[str] = None
    wireless_detail_url: Optional[str] = None
