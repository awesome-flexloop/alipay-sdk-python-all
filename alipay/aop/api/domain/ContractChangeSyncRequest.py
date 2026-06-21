#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AttachmentFileInfo import AttachmentFileInfo
from alipay.aop.api.domain.MetaData import MetaData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContractChangeSyncRequest(AlipayModel):
    attachment_file_info: Optional[AttachmentFileInfo] = None
    biz_scene: Optional[str] = None
    change_type: Optional[str] = None
    contract_id: Optional[str] = None
    contract_name: Optional[str] = None
    contract_source: Optional[str] = None
    domain: Optional[str] = None
    meta_datas: Optional[List[MetaData]] = None
    sync_mode: Optional[str] = None
    sys_source: Optional[str] = None
