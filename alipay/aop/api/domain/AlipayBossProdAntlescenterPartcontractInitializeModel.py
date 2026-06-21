#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AntlescenterFileDTO import AntlescenterFileDTO
from alipay.aop.api.domain.AntlescenterProcessDTO import AntlescenterProcessDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdAntlescenterPartcontractInitializeModel(AlipayModel):
    app_name: Optional[str] = None
    applicant: Optional[str] = None
    applicant_sector: Optional[str] = None
    application_time: Optional[str] = None
    application_type: Optional[str] = None
    archive_no: Optional[str] = None
    archive_time: Optional[str] = None
    contract_name: Optional[str] = None
    contract_no: Optional[str] = None
    contract_tag: Optional[str] = None
    effect_end_time: Optional[str] = None
    effect_start_time: Optional[str] = None
    expect_time: Optional[str] = None
    file_no: Optional[str] = None
    nick_name: Optional[str] = None
    operator_time: Optional[str] = None
    operator_type: Optional[str] = None
    ori_attachment_file_addr: Optional[List[AntlescenterFileDTO]] = None
    ori_contract_file_addr: Optional[List[AntlescenterFileDTO]] = None
    other_company: Optional[str] = None
    our_company: Optional[str] = None
    process_d_t_o: Optional[AntlescenterProcessDTO] = None
    process_source: Optional[str] = None
    real_name: Optional[str] = None
    seal_order: Optional[str] = None
    seal_type: Optional[str] = None
    sign_task_type: Optional[str] = None
    source_id: Optional[str] = None
    source_no: Optional[str] = None
    source_url: Optional[str] = None
    tenant: Optional[str] = None
    work_no: Optional[str] = None
