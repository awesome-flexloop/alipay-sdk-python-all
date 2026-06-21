#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ServiceRecordCatRequest import ServiceRecordCatRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCcmServicerecordModifyModel(AlipayModel):
    acid: Optional[str] = None
    aid: Optional[str] = None
    ani: Optional[str] = None
    asid: Optional[str] = None
    category_list: Optional[ServiceRecordCatRequest] = None
    chat_begin_time: Optional[str] = None
    chat_end_time: Optional[str] = None
    city: Optional[str] = None
    creator_id: Optional[str] = None
    discon_symbol: Optional[str] = None
    dnis: Optional[str] = None
    file_size: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    id: Optional[str] = None
    memo: Optional[str] = None
    modifier_id: Optional[str] = None
    outbound_task_id: Optional[str] = None
    satisfaction: Optional[str] = None
    satisfaction_memo: Optional[str] = None
    service_source: Optional[str] = None
    service_time: Optional[str] = None
    skillgroup_id: Optional[str] = None
    skillgroup_name: Optional[str] = None
    status: Optional[str] = None
    tnt_inst_id: Optional[str] = None
    user_id: Optional[str] = None
    verify_result: Optional[str] = None
