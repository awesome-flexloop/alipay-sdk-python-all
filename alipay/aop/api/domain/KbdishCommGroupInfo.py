#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KbdishCommGroupDetailInfo import KbdishCommGroupDetailInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbdishCommGroupInfo(AlipayModel):
    comm_group_id: Optional[str] = None
    create_user: Optional[str] = None
    ext_info: Optional[str] = None
    group_desc: Optional[str] = None
    group_name: Optional[str] = None
    group_type: Optional[str] = None
    kbdish_comm_group_detail_info_list: Optional[List[KbdishCommGroupDetailInfo]] = None
    merchant_id: Optional[str] = None
    update_user: Optional[str] = None
    view_tag: Optional[str] = None
