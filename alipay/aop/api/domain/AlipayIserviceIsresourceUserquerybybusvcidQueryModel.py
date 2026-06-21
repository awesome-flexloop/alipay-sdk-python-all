#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceIsresourceUserquerybybusvcidQueryModel(AlipayModel):
    busvc_id: Optional[str] = None
    query_org_node: Optional[str] = None
    query_role: Optional[str] = None
    query_user_resource: Optional[str] = None
    tnt_inst_id: Optional[str] = None
