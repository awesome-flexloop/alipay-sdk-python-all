#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceIsresourceUserpagequeryQueryModel(AlipayModel):
    busvc_id: Optional[str] = None
    clv_user_ids: Optional[str] = None
    employee_type_code: Optional[str] = None
    name: Optional[str] = None
    org_node_id: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    query_ref_account: Optional[str] = None
    query_role: Optional[str] = None
    skill_group_id: Optional[str] = None
    tnt_inst_id: Optional[str] = None
