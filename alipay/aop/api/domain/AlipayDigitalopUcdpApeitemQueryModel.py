#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ApeRecContext import ApeRecContext
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDigitalopUcdpApeitemQueryModel(AlipayModel):
    context: Optional[ApeRecContext] = None
    custom_id: Optional[str] = None
    exposed_item_list: Optional[str] = None
    item_id_list: Optional[str] = None
    open_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    project_id: Optional[str] = None
    relevant_id: Optional[str] = None
    session_id: Optional[str] = None
    user_id: Optional[str] = None
    user_id_type: Optional[str] = None
