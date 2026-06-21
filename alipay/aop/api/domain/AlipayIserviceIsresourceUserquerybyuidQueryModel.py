#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceIsresourceUserquerybyuidQueryModel(AlipayModel):
    alipay_uid: Optional[str] = None
    query_ref_account: Optional[str] = None
    query_role: Optional[str] = None
    query_serve: Optional[str] = None
    tnt_inst_id: Optional[str] = None
